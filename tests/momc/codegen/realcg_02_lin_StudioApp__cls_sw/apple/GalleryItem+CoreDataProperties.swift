//
//  GalleryItem+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias GalleryItemCoreDataPropertiesSet = NSSet

extension GalleryItem {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<GalleryItem> {
        return NSFetchRequest<GalleryItem>(entityName: "GalleryItem")
    }

    @NSManaged public var faceCount: Int32
    @NSManaged public var forbidDownload: Bool
    @NSManaged public var height: Int32
    @NSManaged public var identifier: String?
    @NSManaged public var imageUrl: String?
    @NSManaged public var imgName: String?
    @NSManaged public var width: Int32
    @NSManaged public var orderItemProductX: NSSet?

}

// MARK: Generated accessors for orderItemProductX
extension GalleryItem {

    @objc(addOrderItemProductXObject:)
    @NSManaged public func addToOrderItemProductX(_ value: OrderItemProduct)

    @objc(removeOrderItemProductXObject:)
    @NSManaged public func removeFromOrderItemProductX(_ value: OrderItemProduct)

    @objc(addOrderItemProductX:)
    @NSManaged public func addToOrderItemProductX(_ values: NSSet)

    @objc(removeOrderItemProductX:)
    @NSManaged public func removeFromOrderItemProductX(_ values: NSSet)

}

extension GalleryItem : Identifiable {

}
