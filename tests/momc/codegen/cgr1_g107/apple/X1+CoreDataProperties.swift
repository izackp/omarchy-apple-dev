//
//  X1+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import Other

public typealias X1CoreDataPropertiesSet = NSSet

extension X1 {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<X1> {
        return NSFetchRequest<X1>(entityName: "X1")
    }

    @NSManaged public var URL6: Float
    @NSManaged public var gamma7: NSNumber?
    @NSManaged public var x: NSSet?
    @NSManaged public var isOn: Y2?

}

// MARK: Generated accessors for x
extension X1 {

    @objc(addXObject:)
    @NSManaged public func addToX(_ value: Y2)

    @objc(removeXObject:)
    @NSManaged public func removeFromX(_ value: Y2)

    @objc(addX:)
    @NSManaged public func addToX(_ values: NSSet)

    @objc(removeX:)
    @NSManaged public func removeFromX(_ values: NSSet)

}
