//
//  C+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData
import M
import Other

public typealias CCoreDataPropertiesSet = NSSet

extension C {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<C> {
        return NSFetchRequest<C>(entityName: "C")
    }

    @NSManaged public var a: A?
    @NSManaged public var b: NSSet?

}

// MARK: Generated accessors for b
extension C {

    @objc(addBObject:)
    @NSManaged public func addToB(_ value: B)

    @objc(removeBObject:)
    @NSManaged public func removeFromB(_ value: B)

    @objc(addB:)
    @NSManaged public func addToB(_ values: NSSet)

    @objc(removeB:)
    @NSManaged public func removeFromB(_ values: NSSet)

}

extension C : Identifiable {

}
