//
//  Crop+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias CropCoreDataPropertiesSet = NSSet

extension Crop {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<Crop> {
        return NSFetchRequest<Crop>(entityName: "Crop")
    }

    @NSManaged public var aspect: Float
    @NSManaged public var bottomRightX: Float
    @NSManaged public var bottomRightY: Float
    @NSManaged public var hasSet: Bool
    @NSManaged public var identifier: String?
    @NSManaged public var rotation: Int32
    @NSManaged public var topLeftX: Float
    @NSManaged public var topLeftY: Float
    @NSManaged public var productNode: ProductNode?

}

extension Crop : Identifiable {

}
