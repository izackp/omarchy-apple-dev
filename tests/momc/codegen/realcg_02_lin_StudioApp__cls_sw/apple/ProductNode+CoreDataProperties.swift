//
//  ProductNode+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import PhotoDayShared

public typealias ProductNodeCoreDataPropertiesSet = NSSet

extension ProductNode {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<ProductNode> {
        return NSFetchRequest<ProductNode>(entityName: "ProductNode")
    }

    @NSManaged public var aspect: NSNumber?
    @NSManaged public var desc: String?
    @NSManaged public var identifier: String?
    @NSManaged public var layoutNodeType: String?
    @NSManaged public var nodeID: String?
    @NSManaged public var nodeKey: String?
    @NSManaged public var overlayUrl: String?
    @NSManaged public var photoID: String?
    @NSManaged public var value: String?
    @NSManaged public var background: Background?
    @NSManaged public var crop: Crop?
    @NSManaged public var orderItemProduct: OrderItemProduct?
    @NSManaged public var photo: GalleryItem?

}

extension ProductNode : Identifiable {

}
