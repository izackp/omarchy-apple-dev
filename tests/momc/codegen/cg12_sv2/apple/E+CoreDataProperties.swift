//
//  E+CoreDataProperties.swift
//  
//
//  Created by Isaac Paul on 11/30/26.
//
//  This file was automatically generated and should not be edited.
//

public import Foundation
public import CoreData


public typealias ECoreDataPropertiesSet = NSSet

extension E {

    @nonobjc public class func fetchRequest() -> NSFetchRequest<E> {
        return NSFetchRequest<E>(entityName: "E")
    }

    @NSManaged public var dat: NSDate?
    @NSManaged public var bin: NSData?
    @NSManaged public var u: UUID?
    @NSManaged public var url: URL?
    @NSManaged public var ts: TimeInterval
    @NSManaged public var d: NSDecimalNumber?
    @NSManaged public var s: String?

}

extension E : Identifiable {

}
